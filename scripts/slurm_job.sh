#!/bin/bash
# Template Slurm job for the Alliance Canada clusters. Submit it from
# the repository root:
#
#     sbatch scripts/slurm_job.sh
#
# The array runs one replication block per task. Logs go to logs/
# (named job-jobid_taskid.out), never to the repository root.
# TODO: set the account, the resources and the command.

#SBATCH --job-name=projectname
#SBATCH --account=def-TODO
#SBATCH --time=01:00:00
#SBATCH --cpus-per-task=1
#SBATCH --mem=4G
#SBATCH --array=0-9
#SBATCH --output=logs/%x-%A_%a.out
#SBATCH --error=logs/%x-%A_%a.out

set -euo pipefail

module load python/3.11
source env/bin/activate

# One BLAS thread per process: parallelism comes from the array.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1

python scripts/run_example.py \
    --seed "$((20260101 + SLURM_ARRAY_TASK_ID))" \
    --name "example-task${SLURM_ARRAY_TASK_ID}"
