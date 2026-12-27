"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.invalidMessageSignature import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidMessageSignature_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidMessageSignature

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidMessageSignature
    target = MessageTarget()
