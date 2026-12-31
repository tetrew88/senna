"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolInformationChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolInformationChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolInformationChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolInformationChanged
    target = ProtocolTarget()