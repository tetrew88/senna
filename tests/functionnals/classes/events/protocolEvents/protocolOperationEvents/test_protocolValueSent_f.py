"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolValueSent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolValueSent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolValueSent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolValueSent
    target = ProtocolTarget()