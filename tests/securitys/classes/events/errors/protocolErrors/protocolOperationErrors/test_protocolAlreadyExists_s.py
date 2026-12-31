"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.protocolAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolAlreadyExists
    target = ProtocolTarget()