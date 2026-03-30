# AWS Big Data Benchmark: Spark vs Sequential Python

This project had a dual objective: deploying a distributed cluster on Amazon Web Services (AWS) and using it to evaluate execution times and performance of different data processing paradigms against growing data volumes.

By processing an IMDB dataset (actor and director collaborations), we measured and compared how long it takes to execute the same algorithm using three different approaches:
1. Sequential Python: Single-threaded execution on one machine.
2. Spark Core (RDD): Low-level distributed execution on the cluster.
3. Spark SQL (DataFrames): Distributed execution with the Catalyst optimization engine.

## AWS and Performance Insights
- Infrastructure Deployment: Launching a cluster of 4 EC2 instances (m5.large) on AWS.
- Cloud Benchmarking: Using the Linux time command to measure the elapsed time of real workloads on EC2 instances.
- Overhead Analysis: Empirically verifying why the cloud isn't always the best solution for small data (the cost of initializing Spark across multiple nodes).
- Horizontal Scalability: Visualizing how, from a certain data volume, AWS instances working in parallel outperform sequential processing times.

## Experiment Architecture on AWS
To perform the time measurements, the execution environment was composed of:
- 4 Amazon EC2 instances of the m5.large family (general-purpose optimized).
- Operating System: Ubuntu Linux with 30GB of EBS storage.
- Topology: 1 Master Node and 3 Worker Nodes.
- Automation: Configuration of SSH keys and dependencies (Java, Scala, Spark) via the automatic_deploy.sh script.

## Time Evaluation Methodology
To ensure our AWS measurements were robust:
1. We generated input files of different sizes by multiplying the original dataset (from 1x to 16x).
2. We distributed the files to the EC2 instances using scp.
3. We executed each of the 3 scripts for each file size a total of 3 times, extracting the arithmetic mean of the times.

Example command used in the terminal of our AWS instance to measure time:
```bash
/usr/bin/time $SPARK_HOME/bin/spark-submit \
  --master="spark://<URL_MASTER_AWS>:7077" \
  DF_actorDirector.py
```
