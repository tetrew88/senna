"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.protocolAlreadyExists import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolAlreadyExists_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolAlreadyExists

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolAlreadyExists
    target = ProtocolTarget()