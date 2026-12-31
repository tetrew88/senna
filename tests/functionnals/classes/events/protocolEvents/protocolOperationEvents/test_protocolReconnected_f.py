"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolReconnected import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolReconnected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolReconnected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolReconnected
    target = ProtocolTarget()