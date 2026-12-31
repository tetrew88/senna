"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolSearchStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolSearchStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolSearchStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolSearchStarted
    target = ProtocolTarget()