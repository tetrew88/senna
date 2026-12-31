"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolInitialized
    target = ProtocolTarget()