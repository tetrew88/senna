"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolActivated
    target = ProtocolTarget()