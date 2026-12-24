impl Solution {
    fn recursion(
        triangle: &Vec<Vec<i32>>,
        row: usize,
        col: usize,
        n: usize,
        dp: &mut Vec<Vec<Option<i32>>>,
    ) -> i32 {
        if row == n - 1 {
            return triangle[row][col];
        }

        if let Some(value) = dp[row][col] {
            return value;
        }

        let sum1 = triangle[row][col]
            + Self::recursion(triangle, row + 1, col, n, dp);

        let sum2 = triangle[row][col]
            + Self::recursion(triangle, row + 1, col + 1, n, dp);

        dp[row][col] = Some(sum1.min(sum2));

        dp[row][col].unwrap()
    }

    pub fn minimum_total(triangle: Vec<Vec<i32>>) -> i32 {
        let n = triangle.len();

        let mut dp: Vec<Vec<Option<i32>>> = triangle
            .iter()
            .map(|row| vec![None; row.len()])
            .collect();

        Self::recursion(&triangle, 0, 0, n, &mut dp)
    }
}