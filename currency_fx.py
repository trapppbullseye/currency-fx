#!/usr/bin/env python3
"""Python currency exchange rate API"""
import argparse
def main():
 p=argparse.ArgumentParser(description="Python currency exchange rate API")
 p.add_argument("--version",action="store_true")
 args=p.parse_args()
 if args.version:print("currency-fx v0.1.0");return
 print(f"[21:08] currency-fx ready")
if __name__=="__main__":main()
