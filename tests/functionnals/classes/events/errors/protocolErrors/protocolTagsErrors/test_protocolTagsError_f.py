"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolTagsErrors.protocolTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolTagsError
    target = ProtocolTarget()