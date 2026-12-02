# Robotics — LiDAR Occupancy Grid Mapping

University coursework on polar-to-Cartesian conversion, simulated LiDAR, world-to-grid mapping and warehouse exploration with PyBullet.

## Recorded lab observations
| Resolution | Cells | Scans | Free | Occupied | Unknown |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0.10 m | 14,400 | 58 | 61.0% | 3.0% | 35.9% |
| 0.05 m | 57,600 | 60 | 59.4% | 2.0% | 38.5% |

These are stored notebook results from separate simulated runs, not a controlled benchmark. Halving grid resolution quadruples the number of cells for an unchanged map area.

## Attribution
Coursework based on the Intelligent Mobile Robots lab by Dr. Akram Fatayer at Al-Zaytoonah University of Jordan, with AI-assisted adaptations. See the [original lab](https://github.com/akramfatayer/zuj-robotics/tree/main/labs/lab-04-mapping). Source notebook is withheld pending redistribution permission; this page documents the coursework rather than claiming an independently authored navigation system.
