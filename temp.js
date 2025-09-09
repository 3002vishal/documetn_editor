const { exec } = require("child_process");

const first_name = "Vishal";
const second_name = "Kumar";
const command = `python update_certificate.py ${first_name} ${second_name}`
exec(command, (error, stdout, stderr) => {
    if (error) {
      console.error(`Error: ${error.message}`);
      return res.send("Failed to run Python script");
    }
    if (stderr) {
      console.error(`Stderr: ${stderr}`);
    }
    console.log(`Output: ${stdout}`);
});