"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolExpired
    target = ProtocolTarget()