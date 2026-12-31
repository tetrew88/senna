"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolTagsErrors.protocolTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolTagsError
    target = ProtocolTarget()