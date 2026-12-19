# PaySwift - Manual Testing

## 1. Test Scenarios

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| TS_01 | Verify login using valid 4-digit PIN | User should login successfully |
| TS_02 | Verify login using invalid PIN | Error message should be displayed |
| TS_03 | Verify account lock after 3 failed PIN attempts | Account should be locked for 15 minutes |
| TS_04 | Verify recipient selection using contacts | Selected recipient should be displayed |
| TS_05 | Verify recipient selection using UPI ID | Valid UPI recipient should be accepted |
| TS_06 | Verify minimum transfer amount ₹10 | Amount below ₹10 should be rejected |
| TS_07 | Verify maximum transfer amount ₹50,000 | Amount above ₹50,000 should be rejected |
| TS_08 | Verify daily transfer limit ₹1,00,000 | Transactions exceeding daily limit should be rejected |
| TS_09 | Verify OTP authentication before transfer | Valid OTP should allow transfer |
| TS_10 | Verify network interruption during transfer | Pending message should appear and duplicate debit should not occur |

## 2. Detailed Test Cases

### TC_01 - Valid PIN Login
- Preconditions: User has a registered account.
- Steps:
  1. Open PaySwift application.
  2. Enter valid 4-digit PIN.
  3. Tap Login.
- Expected Result: User should successfully login.

### TC_02 - Account Lock After Three Failed Attempts
- Preconditions: User account is active.
- Steps:
  1. Enter an incorrect PIN.
  2. Repeat the incorrect PIN entry until three failed attempts.
  3. Try logging in again.
- Expected Result: Account should be locked for 15 minutes.

### TC_03 - Minimum and Maximum Transfer Amount
- Preconditions: User is logged in.
- Steps:
  1. Select a recipient.
  2. Enter ₹5 and tap Pay Now.
  3. Verify validation message.
  4. Enter ₹50,001 and tap Pay Now.
  5. Verify validation message.
- Expected Result: Amount below ₹10 or above ₹50,000 should be rejected.

### TC_04 - Network Interruption During Transfer
- Preconditions: User is logged in and has sufficient balance.
- Steps:
  1. Select a recipient.
  2. Enter a valid transfer amount.
  3. Tap Pay Now.
  4. Interrupt the network during processing.
  5. Check transaction status and account balance.
- Expected Result: Application should display "Transaction Pending — Do Not Retry". Duplicate debit should not occur.

## 3. Defect Report

**Defect ID:** PAY-001

**Title:** Duplicate transfer occurs when user taps Pay Now twice.

**Module:** Money Transfer

**Severity:** Critical

**Priority:** High

**Environment:** Android 14

**Preconditions:** User is logged in and has sufficient account balance.

**Steps to Reproduce:**
1. Open PaySwift application.
2. Select a valid recipient.
3. Enter a valid transfer amount.
4. Tap Pay Now twice quickly.
5. Check API requests and account balance.

**Actual Result:** Two identical transfer API requests are sent, resulting in duplicate debit.

**Expected Result:** Only one transfer request should be processed. Duplicate requests should be prevented using an idempotency key.

**Status:** Open

**Test Type:** Negative Testing / API Testing