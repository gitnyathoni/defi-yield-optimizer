// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;
interface IStrategy {
    function invest(uint256 amount) external returns (uint256);
    function harvest() external returns (uint256);
    function getAPY() external view returns (uint256);
}
