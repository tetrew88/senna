"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolStateChanged
    target = ProtocolTarget()