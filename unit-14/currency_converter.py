
amount_ngn = float(input("Enter any amount in Naira: "))

ngn_to_usd_rate = 0.00065
ngn_to_eur_rate = 0.00060

amount_usd = amount_ngn * ngn_to_usd_rate
amount_eur = amount_ngn * ngn_to_eur_rate

print("---- Naira To Dollars Conversion ----")


print(f"N{amount_ngn:,.2f} to ${amount_usd:,.2f}")


print("---- Naira To Euros Conversion ----")
print(f"N{amount_ngn:,.2f} to E{amount_eur:,.2f}")



