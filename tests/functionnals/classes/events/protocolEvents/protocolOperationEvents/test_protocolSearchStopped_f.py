"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolSearchStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolSearchStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolSearchStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolSearchStopped
    target = ProtocolTarget()