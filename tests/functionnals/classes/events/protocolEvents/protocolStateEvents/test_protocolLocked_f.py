"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolLocked
    target = ProtocolTarget()