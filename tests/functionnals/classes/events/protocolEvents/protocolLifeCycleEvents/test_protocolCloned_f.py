"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolCloned
    target = ProtocolTarget()