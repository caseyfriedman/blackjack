import axios from 'axios';
import { BetType, GameState, UpdateBetResponse } from '.';

export const api = axios.create({
    baseURL: 'https://94f5-74-90-96-4.ngrok.io',
    timeout: 5000
});

api.interceptors.request.use(request => {
    console.log('[API] Starting Request', {
        url: request.url,
        method: request.method,
        data: request.data,
    });
    return request;
});

api.interceptors.response.use(response => {
    console.log('[API] Response', {
        status: response.status,
        url: response.config.url,
        data: response.data
    });
    return response;
});

export const startGame = async (playerId: string): Promise<GameState> => {
    try {
        const res = await api.post(`/start/`, {
            playerId,
            numDecks: 1
        });
        return res.data;
    } catch (e) {
        console.error(e);
        throw e;
    }
};
