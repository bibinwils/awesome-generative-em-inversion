# Deep Generative Models for Electrical and Electromagnetic Geophysical Inversion: A Survey and Evaluation Protocol

Companion repository for the survey *Deep Generative Models for Electrical and Electromagnetic Geophysical Inversion: A Survey and Evaluation Protocol* by Dr Bibin Wilson (2026), available as a preprint on EarthArXiv (version 1, not peer reviewed): [doi.org/10.31223/X5R834](https://doi.org/10.31223/X5R834). It holds the paper list, every table of the survey in machine-readable form, the figures and the search queries.

## Contents

- [Paper list](#paper-list): all 133 works cited in the survey, newest first, with arXiv and DOI links.
- `references.csv`: the same references with year, type (peer-reviewed, arXiv-only, other), arXiv ID and DOI.
- `references.bib`: the same references as BibTeX (`@misc` entries; check fields before reuse).
- `tables/`: every table in the paper as CSV, with its caption in the first row. Numbers in the tables are as reported by the original authors, not re-run.
- `figures/`: the figures of the paper (PDF and PNG).
- `search/`: the keyword queries behind the literature collection and `search_counts.py`, which counts matching records on arXiv and OpenAlex.

## CIRCUIT evaluation protocol and scorecard

The survey proposes CIRCUIT, a seven-criterion evaluation protocol for generative electrical and EM inversion (Section 12), named for the closed loop that a trustworthy inversion must close between model and data. Its criteria are consistency with data (C: re-simulated misfit of every reported model or posterior sample with the true solver), in- and out-of-prior tests (I: held-out models from the training scenario and from an unseen geological scenario), resolution and depth (R: depth of investigation shown, metrics reported above and below it), calibration of uncertainty (C: interval coverage, a proper scoring rule and a reference MCMC posterior on one low-dimensional case), utility and cost (U: training simulations, GPU hours, per-inversion time, forward calls, hardware), independent-solver test data (I: test data from a different code or mesh, with realistic correlated noise) and transfer to field data (T: a public field dataset with independent constraints and a classical inversion of the same data). The criteria and their minimum standards are in [`tables/table-9.csv`](tables/table-9.csv), the reported results in [`tables/table-10.csv`](tables/table-10.csv), the reporting checklist is in Section 12.2 of the paper, and the method taxonomy behind them is in [`tables/table-4.csv`](tables/table-4.csv). The scorecard in [`tables/table-11.csv`](tables/table-11.csv) applies CIRCUIT retrospectively to ten published EM studies chosen to span the four roles and the main EM methods; the scores are the survey author's reading of abstracts and, where readable, full texts, not the original authors' assessment, and "n/r" means "not found in the material read", not "absent". CIRCUIT has not yet been used by independent groups; issues and pull requests that score further studies, or correct a score with a page reference, are welcome.

## Tables

| File | Caption | Rows |
| --- | --- | --- |
| [table-1](tables/table-1.csv) | Table 1: positioning against existing reviews (scope as stated in each review, as far as we could read it; – = not verified against the source, omitted). | 12 |
| [table-2](tables/table-2.csv) | Table 2: method settings that a generative model must match | 5 |
| [table-3](tables/table-3.csv) | Table 3: properties that decide the inversion role | 5 |
| [table-4](tables/table-4.csv) | Table 4: taxonomy of methods | 46 |
| [table-5](tables/table-5.csv) | Table 5: the four roles compared, synthesised from Sections 5 to 8 and 13. Row numbers refer to Table 4. | 4 |
| [table-6](tables/table-6.csv) | Table 6: readiness of each method for generative inversion | 5 |
| [table-7](tables/table-7.csv) | Table 7: simulators with adjoints suitable for generative inversion | 7 |
| [table-8](tables/table-8.csv) | Table 8: public field datasets usable as benchmarks | 8 |
| [table-9](tables/table-9.csv) | Table 9: the seven CIRCUIT criteria, what to report and the minimum standard. | 7 |
| [table-10](tables/table-10.csv) | Table 10: Reported results (as reported, not re-run; n/r = not reported). | 11 |
| [table-11](tables/table-11.csv) | Table 11: CIRCUIT applied retrospectively to ten electrical and EM studies. Y = criterion reported in substance, though not necessarily in every detail of the Section 12.2 checklist; P = partly reported (for example a field comparison without independent constraints, a comparison with MCMC without interval coverage, or inference cost without training cost); n/r = not reported in the abstract or the parts of the paper read for this survey, which does not prove absence; n/a = not applicable because no uncertainty is claimed. Scores were assigned by the author of this survey from abstracts and, where readable, full texts; they are not the original authors' assessments. | 11 |
| [table-12](tables/table-12.csv) | Table 12: open problems stated as testable research questions. | 8 |

## Reproducing the search counts

```
python3 search/search_counts.py search/queries.json --since 2017-01-01 --until 2026-12-22
```

The script needs only the Python standard library and network access to export.arxiv.org and api.openalex.org. It counts records published between the two dates.

## Contributing

Corrections, missing papers and new results are welcome as issues or pull requests. Please cite the original paper for every number you add.

## Citation

If you use the survey, the tables or CIRCUIT, please cite the preprint:

```bibtex
@misc{wilson2026generativeem,
  title     = {{Deep Generative Models for Electrical and Electromagnetic Geophysical Inversion: A Survey and Evaluation Protocol}},
  author    = {Wilson, Bibin},
  year      = {2026},
  publisher = {EarthArXiv},
  doi       = {10.31223/X5R834},
  url       = {https://doi.org/10.31223/X5R834},
  note      = {Preprint, version 1}
}
```

## Licence

Tables, figures and text are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), the same licence as the preprint. Code in `search/` is under the MIT License. See [`LICENSE.md`](LICENSE.md).

## Paper list

### 2026

- [1] R. Lu, "Generative AI and diffusion models in geophysics: A survey," Preprints.org, manuscript 202606.2101, June 2026, doi:10.20944/preprints202606.2101.v1 (not peer reviewed). [DOI](https://doi.org/10.20944/preprints202606.2101.v1)
- [5] Y. Dou, X. Wu, H. Gao, M. Liu, T. Zhao, Z. Zhong, H. Di, M. J. Park, R. G. Clapp, Z. Guo, L. Han, and S. Fomel, "Artificial intelligence for subsurface imaging understanding: A decade review of challenges, methods, benchmarks, and outlook," arXiv:2606.09094, 2026. [arXiv](https://arxiv.org/abs/2606.09094)
- [9] B. Wilson, "TinySSL: Distilled self-supervised pretraining for sub-megabyte MCU models," arXiv:2605.08241, 2026. [arXiv](https://arxiv.org/abs/2605.08241)
- [67] D. Gupta, Y. Shende, A. Das, C. G. Kamra, and D. Gupta, "Joint 3D gravity and magnetic inversion via rectified flow and Ginzburg-Landau guidance," arXiv:2603.06829, 2026. [arXiv](https://arxiv.org/abs/2603.06829)
- [70] G. S. Alberti, D. Lazzaro, S. Morigi, M. Santacesaria, and S. Wang, "Diffusion graph posterior sampling for nonlinear inverse problems with application to electrical impedance tomography," arXiv:2605.19621, 2026. [arXiv](https://arxiv.org/abs/2605.19621)
- [81] X. Guo, T. Xiao, T. Shu, J. Huang, J. Liu, and K. Li, "Physics-informed continuous state space models for probabilistic imaging in complex nonlinear media: A 3D magnetotelluric application," Chaos, Solitons & Fractals, vol. 208, 118347, 2026, doi:10.1016/j.chaos.2026.118347. [DOI](https://doi.org/10.1016/j.chaos.2026.118347)
- [82] J. D. Kim, "Physics-based and data-driven inversion of magnetotelluric data for subsurface imaging," PhD thesis, Massachusetts Institute of Technology, May 2026, hdl:1721.1/174581.
- [107] H. Zhou, H. Sun, R. Guo, M. Li, F. Yang, and S. Xu, "Feature-based inversion of 2.5-D controlled source electromagnetic data using generative priors," IEEE Transactions on Geoscience and Remote Sensing, vol. 64, pp. 1-17, 2026, doi:10.1109/TGRS.2026.3661733; arXiv:2601.02145. [arXiv](https://arxiv.org/abs/2601.02145) · [DOI](https://doi.org/10.1109/TGRS.2026.3661733)
- [111] Q. Huang, S. Wu, and J. Xue, "Data science and machine learning in geo-electromagnetics: A review," Surveys in Geophysics, vol. 47, no. 3, pp. 677-732, 2026 (online 2025), doi:10.1007/s10712-025-09904-9. [DOI](https://doi.org/10.1007/s10712-025-09904-9)
- [113] J. D. Kim, S. Ravela, and R. L. Evans, "The Neuro-Physical Inverter: A modular framework for magnetotelluric inversion coupling ensemble conditioning with residual learning," IEEE Transactions on Geoscience and Remote Sensing, vol. 64, 4507020, 2026, doi:10.1109/TGRS.2026.3740359; arXiv:2610.03225. [arXiv](https://arxiv.org/abs/2610.03225) · [DOI](https://doi.org/10.1109/TGRS.2026.3740359)
- [114] J. D. Kim, S. Ravela, and R. L. Evans, "Ensemble incremental online learning for transferring data-driven magnetotelluric inversion to new geologic settings," arXiv:2612.08342, 2026. [arXiv](https://arxiv.org/abs/2612.08342)
- [115] F. B. Shaik, R. K. Singh, and P. K. Mishra, "Implicit neural representations framework for 1D magnetotelluric inversion," Geophysical Prospecting, vol. 75, no. 1, e70295, 2026, doi:10.1111/1365-2478.70295; arXiv:2606.17069. [arXiv](https://arxiv.org/abs/2606.17069) · [DOI](https://doi.org/10.1111/1365-2478.70295)
- [116] L. Zhou, R. Miele, Z. Gao, J. Gao, and N. Linde, "Approximate Bayesian inversion of geophysical data using flow maps," arXiv:2612.13490, 2026. [arXiv](https://arxiv.org/abs/2612.13490)
- [117] B. Paulwitz and S. Buske, "Probabilistic inversion with flow matching," arXiv:2606.31288, 2026. [arXiv](https://arxiv.org/abs/2606.31288)
- [118] A. Siahkoohi and D. Sabeddu, "On the role of memorization in learned priors for geophysical inverse problems," arXiv:2603.19629, 2026. [arXiv](https://arxiv.org/abs/2603.19629)
- [120] K. Chen, H. Yang, and C. Yi, "Data completion for electrical impedance tomography by conditional diffusion models," arXiv:2602.07813, 2026. [arXiv](https://arxiv.org/abs/2602.07813)
- [124] S. Wu, J. Sun, D. Yang, and J. Chen, "CURIE: A continental-scale probabilistic magnetotelluric reference model of USArray data for the contiguous United States," Geophysical Journal International, ggag451, 2026 (published online 19 October 2026), doi:10.1093/gji/ggag451. [DOI](https://doi.org/10.1093/gji/ggag451)
- [125] S. Wu, J. Sun, and J. Chen, "Continental-scale probabilistic resistivity imaging of Australia using deep learning: Implications for geology, groundwater, and critical minerals," arXiv:2609.19516, 2026. [arXiv](https://arxiv.org/abs/2609.19516)
- [126] C. Zhou, S. Wu, J. Sun, J. Chen, and Y. Huang, "Probabilistic inversion of airborne electromagnetic data using conditional variational autoencoder: Imaging hydrothermal systems at Yellowstone," IEEE Transactions on Geoscience and Remote Sensing, vol. 64, pp. 1-14, 2026, doi:10.1109/TGRS.2026.3681513. [DOI](https://doi.org/10.1109/TGRS.2026.3681513)
- [128] J. L. Hernandez-Mejia, T. C. Johnson, G. E. Hammond, and P. Jaysaval, "Conditional diffusion models for hydrogeologic parameter estimation from electrical resistivity tomography time-lapse data," Advances in Water Resources, vol. 213, 105312, 2026, doi:10.1016/j.advwatres.2026.105312. [DOI](https://doi.org/10.1016/j.advwatres.2026.105312)
- [129] C. L. Bérubé, S. Gagnon, L. M. A. Nagasingha, J.-L. Gagnon, E. R. Kenko, R. Ghanati, and F. Baron, "Learning relaxation time distributions from spectral induced polarization data with a complex-valued variational autoencoder," arXiv:2603.13973, 2026. [arXiv](https://arxiv.org/abs/2603.13973)
- [130] J. Chung, A. Lockwood, and J. Caers, "Continually learning neural-operator surrogate for three-dimensional airborne electromagnetic Bayesian inversion," arXiv:2608.25932, 2026. [arXiv](https://arxiv.org/abs/2608.25932)
- [131] W. Liao, R. Peng, B. Chen, H. Lin, H. Liu, and X. Hu, "Efficient 2-D trans-dimensional Bayesian inversion of MT data using an extended Fourier DeepONet network," Geophysical Journal International, vol. 246, no. 1, ggag134, 2026, doi:10.1093/gji/ggag134. [DOI](https://doi.org/10.1093/gji/ggag134)
- [132] S. Wu and J. Sun, "Probabilistic inversion of electromagnetic data using Stein variational gradient descent," Geophysical Journal International, vol. 247, no. 3, ggag392, 2026, doi:10.1093/gji/ggag392. [DOI](https://doi.org/10.1093/gji/ggag392)

### 2025

- [65] Y. Li, H. Zhang, Z. Yan, and T. Alkhalifah, "DiffusionInv: Prior-enhanced Bayesian full waveform inversion using diffusion models," arXiv:2505.03138, 2025. [arXiv](https://arxiv.org/abs/2505.03138)
- [66] M. Ravasi, "Geophysical inverse problems with measurement-guided diffusion models," arXiv:2501.04881, 2025. [arXiv](https://arxiv.org/abs/2501.04881)
- [69] S. Shi, R. Kang, and P. Liatsis, "A conditional diffusion model for electrical impedance tomography image reconstruction," IEEE Transactions on Instrumentation and Measurement, vol. 74, pp. 1-16, 2025, doi:10.1109/TIM.2025.3550245; arXiv:2412.16979. [arXiv](https://arxiv.org/abs/2412.16979) · [DOI](https://doi.org/10.1109/TIM.2025.3550245)
- [80] P. Goyes-Peñafiel, U. bin Waheed, and H. Arguello, "Physically guided deep unsupervised inversion for 1-D magnetotelluric models," IEEE Geoscience and Remote Sensing Letters, vol. 22, pp. 1-5, 2025, doi:10.1109/LGRS.2025.3528767; arXiv:2410.15274. [arXiv](https://arxiv.org/abs/2410.15274) · [DOI](https://doi.org/10.1109/LGRS.2025.3528767)
- [104] Y. Lin, S. Feng, J. Theiler, Y. Chen, U. Villa, J. Rao, J. Greenhall, C. Pantea, M. A. Anastasio, and B. Wohlberg, "Survey of deep learning and physics-based approaches in computational wave imaging," Proceedings of the IEEE, vol. 113, no. 12, pp. 1384-1417, 2025, doi:10.1109/JPROC.2026.3684003; arXiv:2410.08329. [arXiv](https://arxiv.org/abs/2410.08329) · [DOI](https://doi.org/10.1109/JPROC.2026.3684003)
- [108] O. Castillo-Reyes, J. L. Jiménez-Andrade, R. Dehiya, and U. Iturrarán-Viveros, "Inverse geo-electromagnetic modeling: A systematic review and bibliometric assessment," Frontiers in Earth Science, vol. 13, 1645896, 2025, doi:10.3389/feart.2025.1645896. [DOI](https://doi.org/10.3389/feart.2025.1645896)
- [119] A. S. Akingboye, "Electrical and seismic refraction methods: Fundamental concepts, current trends, and emerging machine learning prospects," Discover Geoscience, vol. 3, no. 1, 87, 2025, doi:10.1007/s44288-025-00169-8; arXiv:2404.00813. [arXiv](https://arxiv.org/abs/2404.00813) · [DOI](https://doi.org/10.1007/s44288-025-00169-8)
- [121] J. L. Pereira and L. Azevedo, "Electrical resistivity tomography inversion combining deep variational autoencoder and stochastic adaptive sampling," Geophysics, vol. 90, no. 2, pp. E41-E50, 2025, doi:10.1190/geo2023-0754.1. [DOI](https://doi.org/10.1190/geo2023-0754.1)
- [123] S. Wu, J. Sun, and J. Chen, "Variational inference for geophysical Bayesian inverse problems using normalizing flows: An unsupervised approach to electromagnetic data inversion," Geophysical Journal International, vol. 242, no. 3, ggaf239, 2025, doi:10.1093/gji/ggaf239. [DOI](https://doi.org/10.1093/gji/ggaf239)
- [127] J. Chen, S. Galli, A. Signora, N. A. L. Sullivan, B. Zhang, and G. Fiandaca, "Rapid Bayesian imaging of large-scale transient electromagnetic data using probabilistic neural networks," Journal of Geophysical Research: Machine Learning and Computation, vol. 2, no. 2, e2024JH000536, 2025, doi:10.1029/2024JH000536. [DOI](https://doi.org/10.1029/2024JH000536)

### 2024

- [68] B. Tong, J. Wang, and D. Liu, "Diff-INR: Generative regularization for electrical impedance tomography," arXiv:2409.04494, 2024. [arXiv](https://arxiv.org/abs/2409.04494)
- [100] G. Daras, H. Chung, C.-H. Lai, Y. Mitsufuji, J. C. Ye, P. Milanfar, A. G. Dimakis, and M. Delbracio, "A survey on diffusion models for inverse problems," arXiv:2410.00083, 2024. [arXiv](https://arxiv.org/abs/2410.00083)
- [112] A. Hadid, T. Chakraborty, and D. Busby, "When geoscience meets generative AI and large language models: Foundations, trends, and future challenges," Expert Systems, vol. 41, no. 10, e13654, 2024, doi:10.1111/exsy.13654; arXiv:2402.03349. [arXiv](https://arxiv.org/abs/2402.03349) · [DOI](https://doi.org/10.1111/exsy.13654)
- [133] H. Zhou, R. Guo, M. Li, F. Yang, S. Xu, and A. Abubakar, "Feature-based magnetotelluric inversion by variational autoencoder using a subdomain encoding scheme," Geophysics, vol. 89, no. 1, pp. WA67-WA83, 2024, doi:10.1190/geo2022-0774.1. [DOI](https://doi.org/10.1190/geo2022-0774.1)

### 2023

- [34] Y. Lipman, R. T. Q. Chen, H. Ben-Hamu, M. Nickel, and M. Le, "Flow matching for generative modeling," in Proc. ICLR, 2023; arXiv:2210.02747. [arXiv](https://arxiv.org/abs/2210.02747)
- [35] X. Liu, C. Gong, and Q. Liu, "Flow straight and fast: Learning to generate and transfer data with rectified flow," in Proc. ICLR, 2023; arXiv:2209.03003. [arXiv](https://arxiv.org/abs/2209.03003)
- [37] H. Chung, J. Kim, M. T. McCann, M. L. Klasky, and J. C. Ye, "Diffusion posterior sampling for general noisy inverse problems," in Proc. ICLR, 2023; arXiv:2209.14687. [arXiv](https://arxiv.org/abs/2209.14687)
- [38] J. Song, A. Vahdat, M. Mardani, and J. Kautz, "Pseudoinverse-guided diffusion models for inverse problems," in Proc. ICLR, 2023.
- [48] Y. Song, P. Dhariwal, M. Chen, and I. Sutskever, "Consistency models," in Proc. ICML, PMLR 202, pp. 32211-32252, 2023; arXiv:2303.01469. [arXiv](https://arxiv.org/abs/2303.01469)
- [63] A. Siahkoohi, G. Rizzuti, R. Orozco, and F. J. Herrmann, "Reliable amortized variational inference with physics-based latent distribution correction," Geophysics, vol. 88, no. 3, pp. R297-R322, 2023, doi:10.1190/geo2022-0472.1; arXiv:2207.11640. [arXiv](https://arxiv.org/abs/2207.11640) · [DOI](https://doi.org/10.1190/geo2022-0472.1)
- [64] F. Wang, X. Huang, and T. Alkhalifah, "A prior regularized full waveform inversion using generative diffusion models," IEEE Transactions on Geoscience and Remote Sensing, vol. 61, pp. 1-11, 2023, doi:10.1109/TGRS.2023.3337014; arXiv:2306.12776. [arXiv](https://arxiv.org/abs/2306.12776) · [DOI](https://doi.org/10.1109/TGRS.2023.3337014)
- [72] S. Levy, E. Laloy, and N. Linde, "Variational Bayesian inference with complex geostatistical priors using inverse autoregressive flows," Computers & Geosciences, vol. 171, 105263, 2023, doi:10.1016/j.cageo.2022.105263. [DOI](https://doi.org/10.1016/j.cageo.2022.105263)
- [109] O. Castillo-Reyes, X. Hu, B. Wang, Y. Wang, and Z. Guo, "Electromagnetic imaging and deep learning for transition to renewable energies: A technology review," Frontiers in Earth Science, vol. 11, 1159910, 2023, doi:10.3389/feart.2023.1159910. [DOI](https://doi.org/10.3389/feart.2023.1159910)
- [110] R. Guo, T. Huang, M. Li, H. Zhang, and Y. C. Eldar, "Physics-embedded machine learning for electromagnetic data imaging: Examining three types of data-driven imaging methods," IEEE Signal Processing Magazine, vol. 40, no. 2, pp. 18-31, 2023, doi:10.1109/MSP.2022.3198805; arXiv:2207.12607. [arXiv](https://arxiv.org/abs/2207.12607) · [DOI](https://doi.org/10.1109/MSP.2022.3198805)
- [122] S. Wu, Q. Huang, and L. Zhao, "Fast Bayesian inversion of airborne electromagnetic data based on the invertible neural network," IEEE Transactions on Geoscience and Remote Sensing, vol. 61, pp. 1-11, 2023, doi:10.1109/TGRS.2023.3264777. [DOI](https://doi.org/10.1109/TGRS.2023.3264777)

### 2022

- [7] B. Wilson, A. Singh, and A. Sethi, "Appraisal of resistivity inversion models with convolutional variational encoder-decoder network," IEEE Transactions on Geoscience and Remote Sensing, vol. 60, pp. 1-10, 2022, doi:10.1109/TGRS.2022.3217580. [DOI](https://doi.org/10.1109/TGRS.2022.3217580)
- [8] B. Wilson, R. Kumar, N. Bhogapurapu, A. Singh, and A. Sethi, "Deriving surface resistivity from polarimetric SAR data using dual-input UNet," arXiv:2207.01811, 2022. [arXiv](https://arxiv.org/abs/2207.01811)
- [36] R. Rombach, A. Blattmann, D. Lorenz, P. Esser, and B. Ommer, "High-resolution image synthesis with latent diffusion models," in Proc. CVPR, 2022, doi:10.1109/CVPR52688.2022.01042; arXiv:2112.10752. [arXiv](https://arxiv.org/abs/2112.10752) · [DOI](https://doi.org/10.1109/CVPR52688.2022.01042)
- [49] T. Salimans and J. Ho, "Progressive distillation for fast sampling of diffusion models," in Proc. ICLR, 2022; arXiv:2202.00512. [arXiv](https://arxiv.org/abs/2202.00512)
- [50] B. Kawar, M. Elad, S. Ermon, and J. Song, "Denoising diffusion restoration models," in NeurIPS, 2022; arXiv:2201.11793. [arXiv](https://arxiv.org/abs/2201.11793)
- [62] X. Zhao, A. Curtis, and X. Zhang, "Bayesian seismic tomography using normalizing flows," Geophysical Journal International, vol. 228, no. 1, pp. 213-239, 2022, doi:10.1093/gji/ggab298. [DOI](https://doi.org/10.1093/gji/ggab298)
- [71] J. Lopez-Alvis, F. Nguyen, M. C. Looms, and T. Hermans, "Geophysical inversion using a variational autoencoder to model an assembled spatial prior uncertainty," Journal of Geophysical Research: Solid Earth, vol. 127, no. 3, e2021JB022581, 2022, doi:10.1029/2021JB022581. [DOI](https://doi.org/10.1029/2021JB022581)
- [73] T. M. Hansen and C. C. Finlay, "Use of machine learning to estimate statistics of the posterior distribution in probabilistic inverse problems: An application to airborne EM data," Journal of Geophysical Research: Solid Earth, vol. 127, no. 11, e2022JB024703, 2022, doi:10.1029/2022JB024703. [DOI](https://doi.org/10.1029/2022JB024703)
- [84] M. R. Asif, N. Foged, P. K. Maurya, D. J. Grombacher, A. V. Christiansen, E. Auken, and J. J. Larsen, "Integrating neural networks in least-squares inversion of airborne time-domain electromagnetic data," Geophysics, vol. 87, no. 4, pp. E177-E187, 2022, doi:10.1190/geo2021-0335.1. [DOI](https://doi.org/10.1190/geo2021-0335.1)
- [88] C. Deng, S. Feng, H. Wang, X. Zhang, P. Jin, Y. Feng, Q. Zeng, Y. Chen, and Y. Lin, "OpenFWI: Large-scale multi-structural benchmark datasets for full waveform inversion," in NeurIPS Datasets and Benchmarks Track, 2022; arXiv:2111.02926. [arXiv](https://arxiv.org/abs/2111.02926)
- [93] M. Jessell, J. Guo, Y. Li, M. Lindsay, R. Scalzo, J. Giraud, G. Pirot, E. Cripps, and V. Ogarko, "Into the Noddyverse: A massive data store of 3D geological models for machine learning and inversion applications," Earth System Science Data, vol. 14, no. 1, pp. 381-392, 2022, doi:10.5194/essd-14-381-2022. [DOI](https://doi.org/10.5194/essd-14-381-2022)
- [103] J. Ho and T. Salimans, "Classifier-free diffusion guidance," arXiv:2207.12598, 2022. [arXiv](https://arxiv.org/abs/2207.12598)
- [106] Y. Song, L. Shen, L. Xing, and S. Ermon, "Solving inverse problems in medical imaging with score-based generative models," in Proc. ICLR, 2022; arXiv:2111.08005. [arXiv](https://arxiv.org/abs/2111.08005)

### 2021

- [2] S. Yu and J. Ma, "Deep learning for geophysics: Current and future trends," Reviews of Geophysics, vol. 59, no. 3, e2021RG000742, 2021, doi:10.1029/2021RG000742. [DOI](https://doi.org/10.1029/2021RG000742)
- [4] A. Adler, M. Araya-Polo, and T. Poggio, "Deep learning for seismic inverse problems: Toward the acceleration of geophysical analysis workflows," IEEE Signal Processing Magazine, vol. 38, no. 2, pp. 89-119, 2021, doi:10.1109/MSP.2020.3037429. [DOI](https://doi.org/10.1109/MSP.2020.3037429)
- [6] J. Lopez-Alvis, E. Laloy, F. Nguyen, and T. Hermans, "Deep generative models in inversion: The impact of the generator's nonlinearity and development of a new approach based on a variational autoencoder," Computers & Geosciences, vol. 152, 104762, 2021, doi:10.1016/j.cageo.2021.104762; arXiv:2008.12056. [arXiv](https://arxiv.org/abs/2008.12056) · [DOI](https://doi.org/10.1016/j.cageo.2021.104762)
- [33] Y. Song, J. Sohl-Dickstein, D. P. Kingma, A. Kumar, S. Ermon, and B. Poole, "Score-based generative modeling through stochastic differential equations," in Proc. ICLR, 2021; arXiv:2011.13456. [arXiv](https://arxiv.org/abs/2011.13456)
- [45] G. Papamakarios, E. Nalisnick, D. J. Rezende, S. Mohamed, and B. Lakshminarayanan, "Normalizing flows for probabilistic modeling and inference," Journal of Machine Learning Research, vol. 22, no. 57, pp. 1-64, 2021; arXiv:1912.02762. [arXiv](https://arxiv.org/abs/1912.02762)
- [47] J. Song, C. Meng, and S. Ermon, "Denoising diffusion implicit models," in Proc. ICLR, 2021; arXiv:2010.02502. [arXiv](https://arxiv.org/abs/2010.02502)
- [52] Z. Li, N. Kovachki, K. Azizzadenesheli, B. Liu, K. Bhattacharya, A. Stuart, and A. Anandkumar, "Fourier neural operator for parametric partial differential equations," in Proc. ICLR, 2021; arXiv:2010.08895. [arXiv](https://arxiv.org/abs/2010.08895)
- [53] L. Lu, P. Jin, G. Pang, Z. Zhang, and G. E. Karniadakis, "Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators," Nature Machine Intelligence, vol. 3, no. 3, pp. 218-229, 2021, doi:10.1038/s42256-021-00302-5. [DOI](https://doi.org/10.1038/s42256-021-00302-5)
- [76] V. Puzyrev and A. Swidinsky, "Inversion of 1D frequency- and time-domain electromagnetic data with convolutional neural networks," Computers & Geosciences, vol. 149, 104681, 2021, doi:10.1016/j.cageo.2020.104681. [DOI](https://doi.org/10.1016/j.cageo.2020.104681)
- [79] M. Aleardi, A. Vinciguerra, and A. Hojat, "A convolutional neural network approach to electrical resistivity tomography," Journal of Applied Geophysics, vol. 193, 104434, 2021, doi:10.1016/j.jappgeo.2021.104434. [DOI](https://doi.org/10.1016/j.jappgeo.2021.104434)
- [85] T. S. Bording, M. R. Asif, A. S. Barfod, J. J. Larsen, B. Zhang, D. J. Grombacher, A. V. Christiansen, K. W. Engebretsen, J. B. Pedersen, P. K. Maurya, and E. Auken, "Machine learning based fast forward modelling of ground-based time-domain electromagnetic data," Journal of Applied Geophysics, vol. 187, 104290, 2021, doi:10.1016/j.jappgeo.2021.104290. [DOI](https://doi.org/10.1016/j.jappgeo.2021.104290)
- [102] P. Dhariwal and A. Nichol, "Diffusion models beat GANs on image synthesis," in NeurIPS, 2021; arXiv:2105.05233. [arXiv](https://arxiv.org/abs/2105.05233)

### 2020

- [27] G. Blanchy, S. Saneiyan, J. Boyd, P. McLachlan, and A. Binley, "ResIPy, an intuitive open source software for complex geoelectrical inversion/modeling," Computers & Geosciences, vol. 137, 104423, 2020, doi:10.1016/j.cageo.2020.104423. [DOI](https://doi.org/10.1016/j.cageo.2020.104423)
- [32] J. Ho, A. Jain, and P. Abbeel, "Denoising diffusion probabilistic models," in NeurIPS, 2020; arXiv:2006.11239. [arXiv](https://arxiv.org/abs/2006.11239)
- [46] K. Cranmer, J. Brehmer, and G. Louppe, "The frontier of simulation-based inference," Proceedings of the National Academy of Sciences, vol. 117, no. 48, pp. 30055-30062, 2020, doi:10.1073/pnas.1912789117; arXiv:1911.01429. [arXiv](https://arxiv.org/abs/1911.01429) · [DOI](https://doi.org/10.1073/pnas.1912789117)
- [59] L. Mosser, O. Dubrule, and M. J. Blunt, "Stochastic seismic waveform inversion using generative adversarial networks as a geological prior," Mathematical Geosciences, vol. 52, pp. 53-79, 2020, doi:10.1007/s11004-019-09832-6; arXiv:1806.03720. [arXiv](https://arxiv.org/abs/1806.03720) · [DOI](https://doi.org/10.1007/s11004-019-09832-6)
- [74] X. Zhang and A. Curtis, "Seismic tomography using variational inference methods," Journal of Geophysical Research: Solid Earth, vol. 125, no. 4, e2019JB018589, 2020, doi:10.1029/2019JB018589. [DOI](https://doi.org/10.1029/2019JB018589)
- [77] B. Liu, Q. Guo, S. Li, B. Liu, Y. Ren, Y. Pang, X. Guo, L. Liu, and P. Jiang, "Deep learning inversion of electrical resistivity data," IEEE Transactions on Geoscience and Remote Sensing, vol. 58, no. 8, pp. 5715-5728, 2020, doi:10.1109/TGRS.2020.2969040. [DOI](https://doi.org/10.1109/TGRS.2020.2969040)
- [78] D. Moghadas, "One-dimensional deep learning inversion of electromagnetic induction data using convolutional neural network," Geophysical Journal International, vol. 222, no. 1, pp. 247-259, 2020, doi:10.1093/gji/ggaa161. [DOI](https://doi.org/10.1093/gji/ggaa161)

### 2019

- [3] K. J. Bergen, P. A. Johnson, M. V. de Hoop, and G. C. Beroza, "Machine learning for data-driven discovery in solid Earth geoscience," Science, vol. 363, no. 6433, eaau0323, 2019, doi:10.1126/science.aau0323. [DOI](https://doi.org/10.1126/science.aau0323)
- [24] D. Werthmüller, W. A. Mulder, and E. C. Slob, "emg3d: A multigrid solver for 3D electromagnetic diffusion," Journal of Open Source Software, vol. 4, no. 39, 1463, 2019, doi:10.21105/joss.01463. [DOI](https://doi.org/10.21105/joss.01463)
- [42] L. Ardizzone, J. Kruse, S. Wirkert, D. Rahner, E. W. Pellegrini, R. S. Klessen, L. Maier-Hein, C. Rother, and U. Köthe, "Analyzing inverse problems with invertible neural networks," in Proc. ICLR, 2019; arXiv:1808.04730. [arXiv](https://arxiv.org/abs/1808.04730)
- [51] M. Raissi, P. Perdikaris, and G. E. Karniadakis, "Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations," Journal of Computational Physics, vol. 378, pp. 686-707, 2019, doi:10.1016/j.jcp.2018.10.045. [DOI](https://doi.org/10.1016/j.jcp.2018.10.045)
- [58] E. Laloy, N. Linde, C. Ruffino, R. Hérault, G. Gasso, and D. Jacques, "Gradient-based deterministic inversion of geophysical data with generative adversarial networks: Is it feasible?" Computers & Geosciences, vol. 133, 104333, 2019, doi:10.1016/j.cageo.2019.104333. [DOI](https://doi.org/10.1016/j.cageo.2019.104333)
- [61] S. Chan and A. H. Elsheikh, "Parametric generation of conditional geological realizations using generative neural networks," Computational Geosciences, vol. 23, no. 5, pp. 925-952, 2019, doi:10.1007/s10596-019-09850-7. [DOI](https://doi.org/10.1007/s10596-019-09850-7)
- [75] V. Puzyrev, "Deep learning electromagnetic inversion with convolutional neural networks," Geophysical Journal International, vol. 218, no. 2, pp. 817-832, 2019, doi:10.1093/gji/ggz204. [DOI](https://doi.org/10.1093/gji/ggz204)
- [83] D. Conway, B. Alexander, M. King, G. Heinson, and Y. H. Kee, "Inverting magnetotelluric responses in a three-dimensional earth using fast forward approximations based on artificial neural networks," Computers & Geosciences, vol. 127, pp. 44-52, 2019, doi:10.1016/j.cageo.2019.03.002. [DOI](https://doi.org/10.1016/j.cageo.2019.03.002)
- [105] Y. Song and S. Ermon, "Generative modeling by estimating gradients of the data distribution," in NeurIPS, 2019; arXiv:1907.05600. [arXiv](https://arxiv.org/abs/1907.05600)

### 2018

- [44] D. Ulyanov, A. Vedaldi, and V. Lempitsky, "Deep image prior," in Proc. CVPR, 2018, pp. 9446-9454, doi:10.1109/CVPR.2018.00984. [DOI](https://doi.org/10.1109/CVPR.2018.00984)
- [57] E. Laloy, R. Hérault, D. Jacques, and N. Linde, "Training-image based geostatistical inversion using a spatial generative adversarial neural network," Water Resources Research, vol. 54, no. 1, pp. 381-406, 2018, doi:10.1002/2017WR022148; arXiv:1708.04975. [arXiv](https://arxiv.org/abs/1708.04975) · [DOI](https://doi.org/10.1002/2017WR022148)
- [89] P. A. Bedrosian, J. R. Peacock, E. Bowles-Martinez, A. Schultz, and G. J. Hill, "Crustal inheritance and a top-down control on arc magmatism at Mount St Helens," Nature Geoscience, vol. 11, no. 11, pp. 865-870, 2018, doi:10.1038/s41561-018-0217-2. [DOI](https://doi.org/10.1038/s41561-018-0217-2)
- [101] D. P. Kingma and P. Dhariwal, "Glow: Generative flow with invertible 1x1 convolutions," in NeurIPS, 2018; arXiv:1807.03039. [arXiv](https://arxiv.org/abs/1807.03039)

### 2017

- [23] C. Rücker, T. Günther, and F. M. Wagner, "pyGIMLi: An open-source library for modelling and inversion in geophysics," Computers & Geosciences, vol. 109, pp. 106-123, 2017, doi:10.1016/j.cageo.2017.07.011. [DOI](https://doi.org/10.1016/j.cageo.2017.07.011)
- [31] L. Dinh, J. Sohl-Dickstein, and S. Bengio, "Density estimation using Real NVP," in Proc. ICLR, 2017; arXiv:1605.08803. [arXiv](https://arxiv.org/abs/1605.08803)
- [39] I. Gulrajani, F. Ahmed, M. Arjovsky, V. Dumoulin, and A. Courville, "Improved training of Wasserstein GANs," in NeurIPS, 2017; arXiv:1704.00028. [arXiv](https://arxiv.org/abs/1704.00028)
- [41] P. Isola, J.-Y. Zhu, T. Zhou, and A. A. Efros, "Image-to-image translation with conditional adversarial networks," in Proc. CVPR, 2017, pp. 5967-5976, doi:10.1109/CVPR.2017.632; arXiv:1611.07004. [arXiv](https://arxiv.org/abs/1611.07004) · [DOI](https://doi.org/10.1109/CVPR.2017.632)
- [43] A. Bora, A. Jalal, E. Price, and A. G. Dimakis, "Compressed sensing using generative models," in Proc. ICML, 2017, pp. 537-546; arXiv:1703.03208. [arXiv](https://arxiv.org/abs/1703.03208)
- [54] A. van den Oord, O. Vinyals, and K. Kavukcuoglu, "Neural discrete representation learning," in NeurIPS, 2017; arXiv:1711.00937. [arXiv](https://arxiv.org/abs/1711.00937)
- [56] E. Laloy, R. Hérault, J. Lee, D. Jacques, and N. Linde, "Inversion using a new low-dimensional representation of complex binary geological media based on a deep neural network," Advances in Water Resources, vol. 110, pp. 387-405, 2017, doi:10.1016/j.advwatres.2017.09.029. [DOI](https://doi.org/10.1016/j.advwatres.2017.09.029)
- [60] L. Mosser, O. Dubrule, and M. J. Blunt, "Reconstruction of three-dimensional porous media using generative adversarial neural networks," Physical Review E, vol. 96, no. 4, 043309, 2017, doi:10.1103/PhysRevE.96.043309. [DOI](https://doi.org/10.1103/PhysRevE.96.043309)
- [95] M. Heusel, H. Ramsauer, T. Unterthiner, B. Nessler, and S. Hochreiter, "GANs trained by a two time-scale update rule converge to a local Nash equilibrium," in NeurIPS, 2017; arXiv:1706.08500. [arXiv](https://arxiv.org/abs/1706.08500)
- [97] B. Lakshminarayanan, A. Pritzel, and C. Blundell, "Simple and scalable predictive uncertainty estimation using deep ensembles," in NeurIPS, 2017; arXiv:1612.01474. [arXiv](https://arxiv.org/abs/1612.01474)

### 2016

- [25] K. Key, "MARE2DEM: A 2-D inversion code for controlled-source electromagnetic and magnetotelluric data," Geophysical Journal International, vol. 207, no. 1, pp. 571-588, 2016, doi:10.1093/gji/ggw290. [DOI](https://doi.org/10.1093/gji/ggw290)
- [96] Y. Gal and Z. Ghahramani, "Dropout as a Bayesian approximation: Representing model uncertainty in deep learning," in Proc. ICML, 2016; arXiv:1506.02142. [arXiv](https://arxiv.org/abs/1506.02142)

### 2015

- [16] E. Auken et al., "An overview of a highly versatile forward and stable inverse algorithm for airborne, ground-based and borehole electromagnetic and electric data," Exploration Geophysics, vol. 46, no. 3, pp. 223-235, 2015, doi:10.1071/EG13097. [DOI](https://doi.org/10.1071/EG13097)
- [22] R. Cockett, S. Kang, L. J. Heagy, A. Pidlisecky, and D. W. Oldenburg, "SimPEG: An open source framework for simulation and gradient based parameter estimation in geophysical applications," Computers & Geosciences, vol. 85, pp. 142-154, 2015, doi:10.1016/j.cageo.2015.09.015. [DOI](https://doi.org/10.1016/j.cageo.2015.09.015)
- [30] D. J. Rezende and S. Mohamed, "Variational inference with normalizing flows," in Proc. ICML, 2015; arXiv:1505.05770. [arXiv](https://arxiv.org/abs/1505.05770)
- [40] K. Sohn, H. Lee, and X. Yan, "Learning structured output representation using deep conditional generative models," in NeurIPS, 2015.

### 2014

- [26] A. Kelbert, N. Meqbel, G. D. Egbert, and K. Tandon, "ModEM: A modular system for inversion of electromagnetic geophysical data," Computers & Geosciences, vol. 66, pp. 40-53, 2014, doi:10.1016/j.cageo.2014.01.010. [DOI](https://doi.org/10.1016/j.cageo.2014.01.010)
- [28] D. P. Kingma and M. Welling, "Auto-encoding variational Bayes," in Proc. ICLR, 2014; arXiv:1312.6114. [arXiv](https://arxiv.org/abs/1312.6114)
- [29] I. Goodfellow et al., "Generative adversarial nets," in Advances in Neural Information Processing Systems (NeurIPS), 2014.
- [55] M. Mirza and S. Osindero, "Conditional generative adversarial nets," arXiv:1411.1784, 2014. [arXiv](https://arxiv.org/abs/1411.1784)
- [87] G. Mariethoz and J. Caers, Multiple-Point Geostatistics: Stochastic Modeling with Training Images. Wiley, 2014, doi:10.1002/9781118662953. [DOI](https://doi.org/10.1002/9781118662953)

### 2013

- [13] M. H. Loke, J. E. Chambers, D. F. Rucker, O. Kuras, and P. B. Wilkinson, "Recent developments in the direct-current geoelectrical imaging method," Journal of Applied Geophysics, vol. 95, pp. 135-156, 2013, doi:10.1016/j.jappgeo.2013.02.017. [DOI](https://doi.org/10.1016/j.jappgeo.2013.02.017)

### 2012

- [14] A. D. Chave and A. G. Jones, Eds., The Magnetotelluric Method: Theory and Practice. Cambridge University Press, 2012, doi:10.1017/CBO9781139020138. [DOI](https://doi.org/10.1017/CBO9781139020138)
- [17] A. Kemna et al., "An overview of the spectral induced polarization method for near-surface applications," Near Surface Geophysics, vol. 10, no. 6, pp. 453-468, 2012, doi:10.3997/1873-0604.2012027. [DOI](https://doi.org/10.3997/1873-0604.2012027)
- [20] A. Ray and K. Key, "Bayesian inversion of marine CSEM data with a trans-dimensional self parametrizing algorithm," Geophysical Journal International, vol. 191, no. 3, pp. 1135-1151, 2012, doi:10.1111/j.1365-246X.2012.05677.x. [DOI](https://doi.org/10.1111/j.1365-246X.2012.05677.x)
- [99] E. Laloy and J. A. Vrugt, "High-dimensional posterior exploration of hydrologic models using multiple-try DREAM(ZS) and high-performance computing," Water Resources Research, vol. 48, no. 1, 2012, doi:10.1029/2011WR010608. [DOI](https://doi.org/10.1029/2011WR010608)

### 2011

- [19] B. J. Minsley, "A trans-dimensional Bayesian Markov chain Monte Carlo algorithm for model assessment using frequency-domain electromagnetic data," Geophysical Journal International, vol. 187, no. 1, pp. 252-272, 2011, doi:10.1111/j.1365-246X.2011.05165.x. [DOI](https://doi.org/10.1111/j.1365-246X.2011.05165.x)

### 2010

- [15] S. Constable, "Ten years of marine CSEM for hydrocarbon exploration," Geophysics, vol. 75, no. 5, pp. 75A67-75A81, 2010, doi:10.1190/1.3483451. [DOI](https://doi.org/10.1190/1.3483451)

### 2009

- [21] T. Bodin and M. Sambridge, "Seismic tomography with the reversible jump algorithm," Geophysical Journal International, vol. 178, no. 3, pp. 1411-1436, 2009, doi:10.1111/j.1365-246X.2009.04226.x. [DOI](https://doi.org/10.1111/j.1365-246X.2009.04226.x)
- [92] I. Møller, V. H. Søndergaard, F. Jørgensen, E. Auken, and A. V. Christiansen, "Integrated management and utilization of hydrogeophysical data on a national scale," Near Surface Geophysics, vol. 7, no. 5-6, pp. 647-659, 2009, doi:10.3997/1873-0604.2009031. [DOI](https://doi.org/10.3997/1873-0604.2009031)

### 2007

- [94] T. Gneiting and A. E. Raftery, "Strictly proper scoring rules, prediction, and estimation," Journal of the American Statistical Association, vol. 102, no. 477, pp. 359-378, 2007, doi:10.1198/016214506000001437. [DOI](https://doi.org/10.1198/016214506000001437)

### 2006

- [90] A. Schultz et al., USArray TA magnetotelluric transfer functions, EarthScope / IRIS data products, 2006-2018, doi:10.17611/DP/EMTF/USARRAY/TA. [DOI](https://doi.org/10.17611/DP/EMTF/USARRAY/TA)

### 2005

- [11] A. Tarantola, Inverse Problem Theory and Methods for Model Parameter Estimation. Philadelphia: SIAM, 2005, doi:10.1137/1.9780898717921. [DOI](https://doi.org/10.1137/1.9780898717921)

### 2004

- [91] K. I. Sørensen and E. Auken, "SkyTEM: A new high-resolution helicopter transient electromagnetic system," Exploration Geophysics, vol. 35, no. 3, pp. 194-202, 2004, doi:10.1071/EG04194. [DOI](https://doi.org/10.1071/EG04194)

### 2003

- [98] L. A. Gallardo and M. A. Meju, "Characterization of heterogeneous near-surface materials by joint 2D inversion of DC resistivity and seismic data," Geophysical Research Letters, vol. 30, no. 13, 1658, 2003, doi:10.1029/2003GL017370. [DOI](https://doi.org/10.1029/2003GL017370)

### 2002

- [12] M. Sambridge and K. Mosegaard, "Monte Carlo methods in geophysical inverse problems," Reviews of Geophysics, vol. 40, no. 3, 2002, doi:10.1029/2000RG000089. [DOI](https://doi.org/10.1029/2000RG000089)
- [86] S. Strebelle, "Conditional simulation of complex geological structures using multiple-point statistics," Mathematical Geology, vol. 34, no. 1, pp. 1-21, 2002, doi:10.1023/A:1014009426274. [DOI](https://doi.org/10.1023/A:1014009426274)

### 1994

- [18] D. W. Oldenburg and Y. Li, "Inversion of induced polarization data," Geophysics, vol. 59, no. 9, pp. 1327-1341, 1994, doi:10.1190/1.1443692. [DOI](https://doi.org/10.1190/1.1443692)

### 1987

- [10] S. C. Constable, R. L. Parker, and C. G. Constable, "Occam's inversion: A practical algorithm for generating smooth models from electromagnetic sounding data," Geophysics, vol. 52, no. 3, pp. 289-300, 1987, doi:10.1190/1.1442303. [DOI](https://doi.org/10.1190/1.1442303)
