"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.protocolPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolPriorityError
    target = ProtocolTarget()