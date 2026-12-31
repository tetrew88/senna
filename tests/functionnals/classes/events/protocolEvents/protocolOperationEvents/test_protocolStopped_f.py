"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolStopped
    target = ProtocolTarget()