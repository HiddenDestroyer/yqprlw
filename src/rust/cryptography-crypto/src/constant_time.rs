// 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
// This file is dual licensed under the terms of the Apache License, Version
// 2.0, and the BSD License. See the LICENSE file in the root of this repository
// for complete details.

/// Performs a constant-time comparison of two byte slices.
pub fn bytes_eq(a: &[u8], b: &[u8]) -> bool {
    if a.len() != b.len() {
        return false;
    }

    openssl::memcmp::eq(a, b)
}
