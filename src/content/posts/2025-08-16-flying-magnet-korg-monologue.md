---
title: "Flying magnets! How do they work?!"
tags: ["magnets", "audio"]
---

Years ago, during the start of covid, I wanted to replicate the [Arduino magnetic levitation system](https://mekonik.wordpress.com/2009/03/02/my-first-arduino-project/) I saw my colleague build back in 2009. I know almost nothing about electrical engineering or control systems and when I tried this in 2020 I wasn't even close to making it work. But now armed with LLMs, a 3D printer, and a willingness to buy whatever was needed from AliExpress I made the magnet fly! I even attached it to my Korg Monologue to sonify the control loop. Here's proof:

<iframe width="560" height="315" src="https://www.youtube.com/embed/qTpemqAp6Q0" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

<!--more-->

## Background

You can't balance two permanent magnets in the just the right way to get levitation. It's impossible. [Earnshaw's theorem](https://en.wikipedia.org/wiki/Earnshaw%27s_theorem#:~:text=Earnshaw's%20theorem%20states%20that%20a,mathematician%20Samuel%20Earnshaw%20in%201842.) proves it. The hack to make maglev possible is to use one permanent magnet and one dynamic magnet which is controled by some system. The common approach is to use an electromagnet and a [PID loop](https://en.wikipedia.org/wiki/Proportional%E2%80%93integral%E2%80%93derivative_controller) (which is what I ended up doing) but it's also possible to use [gyroscopic stability](https://en.wikipedia.org/wiki/Spin-stabilized_magnetic_levitation), superconductors, diamagnets, or [strong focusing](https://en.wikipedia.org/wiki/Strong_focusing).

There are plenty of videos online with people floating their magnets while calmly talking about how they set up the device and everything worked no problem, #diy #simpleproject #stemlearningforkids. These are all lies. Despite what you may be led to believe, getting that magnet to fly is horrifically difficult. It took me weeks (months?) of trial and error to get it right. I even saw some videos where they built up the whole system and started controlling the magnet but only at the very end do they reveal that they never got their magnet to fly. Never see that kind of thing of YouTube.


## Materials

Here's what we need:

+ A permanent magnet
+ An electromaget
+ A power supply for the electromagnet
+ A sensor to measure the distance between the magnets
+ A computer to control the distance the distance between the magnets
+ A platform to put everything on

### The permanent magnet.

This one is easy. I bought a pack of neodynium magnets years ago to upgrade our collection of things stuck to the refridgerator and used a couple of those. Here's a closeup of the permanent magnet. I stuck some cardboard onto it so soften the impact when it collides with the sensors. 

![perm_magnet](/assets/pix/perm_magnet.jpg)

### The electromagnet.

There are a lot more options here. I initially tried the cheapest electromagnet I could get on Amazon and it never felt like it had enough juice to get anything flying. Maybe if I tuned the system perfectly and kept the levitating magnet very close it could have worked but I wasn't having any luck and started experimenting with larger magnets.

#### Option #1 -- Large iron core magnet

The most powerful magnet I tried had an iron core and was measured at 116.3mH. This could pull anything but I was having trouble tuning the PID loop with it.

![big_iron_core](/assets/pix/big_iron_core.jpg)

Perhaps its switching speed is too slow? To measure switching spped I wrote a script on my raspberry pi to flip the magnet on/off in one thread while a seperate thread records readings from a Hall Effect sensor very close to the magnet. Here are the results for the big magnet:

![big_steel_magnet_switching_times.png](/assets/pix/big_steel_magnet_switching_times.png)

#### Option #2 -- Homemade magnet

I suspected I could build a magnet with faster switching times that's still quite powerful by wrapping [magnet wire](https://en.wikipedia.org/wiki/Magnet_wire) around a ferrite core. It took a long time wrapping that wire and I only got 26mH out of it.

![artisanal_magnet](/assets/pix/artisanal_magnet.JPEG)

This magnet would get very hot if I played with it for too long. The 3D printed case would soften up and start to melt. There was loud coil whine. The switching speed was very fast but the magnetic field was complicated.

![homemade_magnet_switching](/assets/pix/homemade_magnet_switching.png)

#### Option #3 (selected) -- Air core solenoid

Electromagnets are useful for controlling water flow. There's a solenoid valve in my espresso machine. I bought a reasonably large solenoid on Alibaba.

![aircore_magnet_ad](/assets/pix/alimag.JPEG)

It only measured 9.72mH but that was plenty for my experiment.

![aircore_magnet](/assets/pix/aircore_magnet.jpg)

The air core magnet switches very fast:

![air_core_magnet_switching](/assets/pix/alibaba_big_solenoid_air_gap_switch.png)

### The Power Supply

The raspberry pi only outputs logic voltage of 3.3V. I need more to power these big magnets. The way to solve this is for the pi to switch a MOSFET which in turn drives current to the magnet. I tried a 9V battery at first. That did not work. 9V batteries have very high internal resistance and can not supply much current. I tried a little RC car power supply also without much luck.

The eventual champion of the power supply bracket was the DP100. I really like this thing and have been using it for all kinds of stuff since buying it for this project.

![dp100](/assets/pix/dp100.jpg)

### Sensors

To measure the distance between the permanent magnet and the electromagnet I used a Hall Effect sensor placed **underneath** the permanent magnet. Placing the Hall Effect sensor far from the electromagnet greatly simplifes this project because, since magnetic field is inverse to the square of the distance, it means that the sensor will primarily measure the field from the permanent magnet rather than a combined field that includes both magnets. Here it is under the magnet:

![hallsensor](/assets/pix/hallsensor.jpg)

### The Computer

I ran the control loop in Python on a Raspberry Pi. Since the Pi doesn't have analog inputs, it reads the Hall Effect sensor through an MCP3008 ADC over SPI. To drive the MOSFET, I used `pigpio` to output a 5500 Hz PWM signal on GPIO 4.

### The Platform

Everything sits on a 3D-printed stand I designed in OpenSCAD ([platform.scad](/assets/magnet/platform.scad)). The solenoid sits on top pointing down, the Hall Effect sensor sits on a small pedestal underneath, and the permanent magnet floats in between.

## The PID Loop

The full control script is in [pid_duty_magnet.py](/assets/magnet/pid_duty_magnet.py). It uses `simple_pid` with a 3-sample median filter on the Hall sensor voltage:

```python
hall_voltage0 = hall_voltage0_filter.filter(chan0.voltage)
new_duty = pid(hall_voltage0)
new_duty_int = int(new_duty * 255 / 100)
pi.set_PWM_dutycycle(magnet_pin, new_duty_int)
```

Getting to stable parameters (`setpoint = 1.07`, `Kp = 170`, `Ki = 10.0`, `Kd = 5.0`, output limits `(35, 100)`) took a lot of dead ends. Earlier versions tried reading two Hall sensors at once and even fitting a `GradientBoostingRegressor` to subtract out the electromagnet's field, while logging to CSVs to plot afterward in Jupyter. Moving to a single sensor underneath the magnet, adding a background thread so I could type new `kp`/`ki`/`kd`/`setpoint`/`freq` values live in the terminal, and streaming the voltage, error, duty cycle, and P/I/D terms live to [Rerun](https://rerun.io/) made tuning much faster. Once it was stable I could even modulate the setpoint with a sine wave to make the magnet bob up and down.

## The Korg Monologue

The 5500 Hz PWM signal driving the MOSFET also feeds straight into the Korg Monologue's Audio In. As the PID loop adjusts the duty cycle to keep the magnet floating, you hear the control loop directly through the synth.
