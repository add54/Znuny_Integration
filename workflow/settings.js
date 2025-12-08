
module.exports = {
    flowFile: 'flows.json',
    uibuilder: {
        socketPath: '/uibuilder/vendor/socket.io'
    },
    logging: {
        console: {
            level: "info",
            metrics: false,
            audit: false
        }
    }
}
