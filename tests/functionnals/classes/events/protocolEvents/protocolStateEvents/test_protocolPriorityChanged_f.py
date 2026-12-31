"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolPriorityChanged
    target = ProtocolTarget()