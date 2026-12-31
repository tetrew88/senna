"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolModificationDenied
    target = ProtocolTarget()