# Squeaky Clean PDF
![Squeaky Clean PDF](https://github.com/gladstone-9/squeaky-clean-pdf/blob/main/squeaky_clean_pdf_logo.png)


## Authors

Eizaku Asai, Jonathan Cooper, Gabriel Gladstone, and Casey Ladd

## Background

PDFs as an attack vector are growing. A report from HP Wolf Security finds that over 11% of harmful software now use PDFs to spread. PDFs are a ubiquitous form of communication, especially in research, so it is vital to ensure their safety for the end user.

## Use
To validate the safety of PDFs, we introduce **Squeaky Clean PDF**. Squeaky Clean PDF is a website for users to validate their PDFs before they open them. Users simply upload their PDF and receive a malicious score.

## Implementation
To generate the malicious score, we visualize the PDF as a byte plot PNG and classify the image with a classification model. There has been extensive research in malware identification through image visualization, so we trained and tested our model on two large datasets, **CIC** and **VirusShare**, achieving an inference accuracy of **85.2%**.

Squeaky Clean PDF is a simple and reliable way to protect your documents. **Before you open, use Squeaky Clean PDF!**

## Sources
- Check out our journey on [Devpost](https://devpost.com/software/squeaky-clean-pdf)
- Check our our data pipeline on [Edge Impulse](https://studio.edgeimpulse.com/public/659889/live)
