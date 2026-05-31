class AMM:
    def __init__(self):
        self.tokenA_reserve = 0
        self.tokenB_reserve = 0
        self.fee_percent = 0.3

    def add_liquidity(self, tokenA, tokenB):
        self.tokenA_reserve += tokenA
        self.tokenB_reserve += tokenB

        print("\nLiquidity Added Successfully!")
        self.show_reserves()

    def swap_A_to_B(self, amountA):

        fee = (amountA * self.fee_percent) / 100
        amountA_after_fee = amountA - fee

        amountB = (amountA_after_fee * self.tokenB_reserve) / self.tokenA_reserve

        self.tokenA_reserve += amountA_after_fee
        self.tokenB_reserve -= amountB

        print(f"\nFee Charged : {fee:.2f} TokenA")
        print(f"Swapped {amountA} TokenA for {amountB:.2f} TokenB")

        self.show_reserves()

    def swap_B_to_A(self, amountB):

        fee = (amountB * self.fee_percent) / 100
        amountB_after_fee = amountB - fee

        amountA = (amountB_after_fee * self.tokenA_reserve) / self.tokenB_reserve

        self.tokenB_reserve += amountB_after_fee
        self.tokenA_reserve -= amountA

        print(f"\nFee Charged : {fee:.2f} TokenB")
        print(f"Swapped {amountB} TokenB for {amountA:.2f} TokenA")

        self.show_reserves()

    def show_reserves(self):
        print(f"TokenA Reserve : {self.tokenA_reserve}")
        print(f"TokenB Reserve : {self.tokenB_reserve}")


amm = AMM()

amm.add_liquidity(1000, 1000)

amm.swap_A_to_B(100)

amm.swap_B_to_A(50)