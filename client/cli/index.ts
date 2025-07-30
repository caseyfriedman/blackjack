import inquirer from 'inquirer';
import clear from 'clear';
import { submitGuess, startGame, getStatus, updateBet, addFunds, cashOut } from './api';
import numeral from 'numeral';
import figlet from 'figlet';

let debugMode = false;
const debugFn = (...args) => {
    if (debugMode) {
        console.log(...args);
    }
}
const clearConsole = () => {
    if (!debugMode) {
        clear();
    }
}

enum ACTION {
    DO_STUFF,
    EXIT_GAME
}


var ui = new inquirer.ui.BottomBar();

const actionChoices = (gameState: any) => {



    if (true) {
        return [
            { name: 'Start game', value: ACTION.DO_STUFF },
            { name: 'Turn on logging 🌲🪓', value: 'debug' },
        ];
    }
};

const main = async () => {
    clear();

    console.log(figlet.textSync("Flourish!"));

    let isGameActive = true;
    let isGameOver = false;


    while (isGameActive) {
        const { action } = await inquirer.prompt([
            {
                type: 'list',
                name: 'action',
                message: 'Select your action:',
                choices: [
                    ...actionChoices("STUFF"),
                    { name: 'Exit game', value: ACTION.DO_STUFF }
                ]
            }
        ]);

        switch (action) {
            case ACTION.DO_STUFF:
                clearConsole();
                // ui.updateBottomBar(`${formatGameState(gameState, true)}\n`);
                break;
            case 'debug':
                debugMode = true;
                break;
            case ACTION.EXIT_GAME:
                isGameActive = false;
                console.log('Bye!');
                break;
        }
    }
};

main().catch(e => console.error(e));
