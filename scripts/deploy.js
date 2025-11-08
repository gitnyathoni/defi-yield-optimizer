const { ethers } = require("hardhat");
async function main() {
  const YieldOptimizer = await ethers.getContractFactory("YieldOptimizer");
  const contract = await YieldOptimizer.deploy(process.env.TOKEN_ADDRESS);
  await contract.deployed();
  console.log("Deployed to:", contract.address);
}
main().catch(console.error);
