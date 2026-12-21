
<h1 align="center">Texas Aerial Robotics</h1>

<p align="center">
  <strong>TAR Mission 10 Simulation</strong><br>
  Building an intelligent, autonomous drone swarm for the International Aerial Robotics Competition
</p>

<div>

## Mission 10

### The challenge

Mission 10 asks competing teams to create a personal-protection drone swarm that can guide a person safely across a minefield. Each team deploys **four autonomous aerial vehicles**, carrying no more than **1 pound per vehicle**, which work together to map threats, coordinate their movement, and identify a safe route.

The goal is for the person at risk to cross a **100-yard minefield in under 10 minutes** without entering an unsafe area. The drones must locate simulated mines, maintain at least a **1-foot avoidance radius**, communicate with the person, and direct them toward an optimal route in real time.

### Competition objective

The system must operate with onboard computing and minimal infrastructure. The person at risk can direct the swarm using gestures or voice commands, while the drones:

- Survey the minefield and build a shared map
- Detect simulated PFM-1 mines by visual signature
- Avoid mines, obstacles, and one another
- Plan safe paths and recommend the best route
- Communicate directions continuously while the person is moving
- Return and land safely near the person at risk

<table>
  <tr>
    <td><strong>Swarm</strong><br>4 autonomous drones</td>
    <td><strong>Vehicle limit</strong><br>1 lb. maximum each</td>
    <td><strong>Minefield</strong><br>Up to 100 yards across</td>
    <td><strong>Run time</strong><br>Under 10 minutes</td>
  </tr>
</table>

### 2027 mission focus

Mission 10 prioritizes **swarm coordination, mapping, communication, and speed** over specialized mine-detection hardware. Teams are expected to combine inexpensive optical detection with fully autonomous navigation and real-time path planning.

> The key capability is not simply finding mines. It is coordinating four independent aircraft to create a shared, accurate view of the environment and guide a human through it quickly and safely.

<details>
<summary><strong>Scoring considerations</strong></summary>

The judges score the route recommended by the swarm and consider:

- Time required to produce the answer
- Missed mines within the optimum path
- Path length
- Narrowest usable width of the recommended path
- Penalties for vehicles over the weight limit

Each team receives three attempts plus one pass. The highest valid score across the competition runs determines the winner.

</details>

</div>

---

<div>

### Hardware

Our hardware team is building a compact, efficient aerial platform that can be carried, deployed, and operated as part of a four-drone swarm.

- Lightweight drone airframe and propulsion
- Onboard sensing and vision payload
- Flight controller and motor electronics
- Embedded computing for real-time autonomous operation
- Battery, power distribution, and safety systems
- Physical integration and repeatable field testing

### Software

Our software team is responsible for transforming sensor data and swarm behavior into safe, real-time navigation decisions.

- Optical mine and obstacle detection
- Drone localization and state estimation
- Multi-drone mapping and map alignment
- Obstacle avoidance and collision prevention
- Shared-state swarm coordination
- Safe-path search and route selection
- Gesture and voice command processing
- Human direction and landing behavior

### Development goals

| Area | Working objective |
| --- | --- |
| Perception | Reliably recognize simulated mines and surrounding obstacles |
| Mapping | Merge observations into one useful, shared field map |
| Coordination | Keep all four drones separated and synchronized |
| Interaction | Give clear instructions to the person at risk |
| Autonomy | Complete the mission using onboard computation |

</div>
