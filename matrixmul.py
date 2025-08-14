import argparse
from gem5.components.boards.simple_board import SimpleBoard
from gem5.components.cachehierarchies.classic.no_cache import NoCache
from gem5.components.memory.single_channel import SingleChannelDDR3_1600, SingleChannelDDR4_2400
from gem5.components.processors.simple_processor import SimpleProcessor
from gem5.components.processors.cpu_types import CPUTypes
from gem5.resources.resource import AbstractResource
from gem5.simulate.simulator import Simulator
from gem5.isas import ISA

parser = argparse.ArgumentParser()
parser.add_argument("--clk-freq", required=True)
parser.add_argument("--cpu-type", required=True)
parser.add_argument("--mem-type", required=True)
args = parser.parse_args()

cache_hierarchy = NoCache()

# Pick memory type
if args.mem_type == "DDR3_1600":
    memory = SingleChannelDDR3_1600("1GiB")
elif args.mem_type == "DDR4_2400":
    memory = SingleChannelDDR4_2400("1GiB")
else:
    raise ValueError(f"Unsupported memory type: {args.mem_type}")

# Pick CPU type
cpu_type_map = {
    "ATOMIC": CPUTypes.ATOMIC,
    "TIMING": CPUTypes.TIMING,
    "MINOR": CPUTypes.MINOR,
    "O3": CPUTypes.O3
}

processor = SimpleProcessor(
    cpu_type=cpu_type_map[args.cpu_type],
    isa=ISA.X86,
    num_cores=1
)

board = SimpleBoard(
    clk_freq=args.clk_freq,
    processor=processor,
    memory=memory,
    cache_hierarchy=cache_hierarchy,
)

binary = AbstractResource("/workspaces/gem5-tutorial-codespace/matmul.x86")
board.set_se_binary_workload(binary)

simulator = Simulator(board=board)
simulator.run()