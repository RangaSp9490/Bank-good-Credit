$outDir = Join-Path $PSScriptRoot 'data'
New-Item -ItemType Directory -Force -Path $outDir | Out-Null
$random = [System.Random]::new(42)
$snapshot = [datetime]'2025-12-31'
$demographics = [System.Collections.Generic.List[object]]::new()
$accounts = [System.Collections.Generic.List[object]]::new()
$enquiries = [System.Collections.Generic.List[object]]::new()

for ($i = 1; $i -le 240; $i++) {
    $customer = [string](1000000 + $i)
    $bad = if ($random.NextDouble() -lt 0.40) { 1 } else { 0 }
    $demo = [ordered]@{ dt_opened = $snapshot.AddDays(-$random.Next(0,365)); customer_no = $customer; entry_time = $snapshot; Bad_label = $bad }
    for ($f = 1; $f -le 79; $f++) { $demo["feature_$f"] = [math]::Round(($random.NextDouble() * 2 - 1), 4) }
    $demo['feature_1'] = [math]::Round(($bad + $random.NextDouble() - 0.5), 4)
    $demographics.Add([pscustomobject]$demo)

    for ($a = 1; $a -le $random.Next(1,4); $a++) {
        $limit = $random.Next(20000,150000)
        $opened = $snapshot.AddDays(-$random.Next(180,2200))
        $accounts.Add([pscustomobject][ordered]@{
            dt_opened=$snapshot; customer_no=$customer; upload_dt=$snapshot; acct_type=('credit_card','personal_loan','auto_loan')[$random.Next(0,3)]; owner_indic=('primary','joint')[$random.Next(0,2)]; opened_dt=$opened; last_paymt_dt=$snapshot.AddDays(-$random.Next(1,180)); closed_dt=$null; reporting_dt=$snapshot; high_credit_amt=$limit; cur_balance_amt=[math]::Round($limit * (0.25 + $random.NextDouble()*0.6),2); amt_past_due=[math]::Round($bad * $random.NextDouble()*4000,2); paymenthistory1=$random.Next(0,10); paymenthistory2=$random.Next(0,10); paymt_str_dt=$opened; paymt_end_dt=$snapshot; creditlimit=$limit; cashlimit=[math]::Round($limit*0.25,2); rateofinterest=[math]::Round(8+$random.NextDouble()*20,2); paymentfrequency='monthly'; actualpaymentamount=[math]::Round(100+$random.NextDouble()*3000,2)
        })
    }
    for ($e = 1; $e -le $random.Next(0,5); $e++) {
        $enquiries.Add([pscustomobject][ordered]@{ dt_opened=$snapshot; customer_no=$customer; upload_dt=$snapshot; enquiry_dt=$snapshot.AddDays(-$random.Next(0,500)); enq_purpose=('credit_card','loan','mortgage','vehicle')[$random.Next(0,4)]; enq_amt=[math]::Round(1000+$random.NextDouble()*49000,2) })
    }
}
$demographics | Export-Csv (Join-Path $outDir 'Cust_Demographics.csv') -NoTypeInformation
$accounts | Export-Csv (Join-Path $outDir 'Cust_Account.csv') -NoTypeInformation
$enquiries | Export-Csv (Join-Path $outDir 'Cust_Enquiry.csv') -NoTypeInformation
Write-Output "Created synthetic demo CSVs in $outDir"
