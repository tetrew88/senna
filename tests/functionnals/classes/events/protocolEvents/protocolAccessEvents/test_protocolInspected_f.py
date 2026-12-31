"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolAccessEvents.protocolInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolInspected
    target = ProtocolTarget()