"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolModificationDenied
    target = ProtocolTarget()