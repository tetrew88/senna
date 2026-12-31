"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDisabled
    target = ProtocolTarget()