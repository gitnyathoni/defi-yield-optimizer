require("@nomicfoundation/hardhat-toolbox");
module.exports = {
  solidity: "0.8.20",
  networks: {
    mainnet: { url: process.env.ETH_RPC, accounts: [process.env.PRIVATE_KEY] },
    polygon: { url: process.env.POLYGON_RPC, accounts: [process.env.PRIVATE_KEY] }
  }
};
