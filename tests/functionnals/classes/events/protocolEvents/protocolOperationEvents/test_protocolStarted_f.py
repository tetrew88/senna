"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolStarted
    target = ProtocolTarget()