---
maxim_schema: maxim.frontmatter.v1
id: maxim:combinatorics:restricted-integer-partitions
kind: guide
module: combinatorics
section: combinatorics
title: "Generating Functions for Restricted Integer Partitions"
status: in-review
source_custody: partial
current_path: combinatorics/10-RESTRICTED-INTEGER-PARTITIONS.md
canonical_path: combinatorics/10-RESTRICTED-INTEGER-PARTITIONS.md
---
# 10 — Generating Functions for Restricted Integer Partitions

A generating function can count partitions of an integer by encoding the allowed uses of each part size. A partition records which parts occur and how often, without regard to their order. A factor for part size k represents the permitted multiplicities of k. Multiplying the factors combines the choices. [@r35DlmfPartitions]

## Compare two rules for the same sizes

Allow only parts 1, 2, and 3. Repetition is permitted by the product 1/((1−x)(1−x²)(1−x³)), since each factor supplies every nonnegative multiple of its part size. The coefficient of x⁴ counts four partitions: 1+1+1+1, 2+1+1, 2+2, and 3+1. With distinct parts, the product is (1+x)(1+x²)(1+x³). Only 3+1 remains, and the coefficient becomes one. [@r35DlmfPartitions]

## Read the factors before extracting coefficients

A bound on the largest size restricts which factors appear. A bound on multiplicity restricts the terms within one factor. A restriction on the total number of parts can be tracked with a second variable carrying one power per selected part. Identifying which of these conditions a problem imposes prevents a product from counting a related but different family. [@r35DlmfPartitions]

See also [ordinary and exponential generating functions](03-GENERATING-FUNCTIONS.md).
