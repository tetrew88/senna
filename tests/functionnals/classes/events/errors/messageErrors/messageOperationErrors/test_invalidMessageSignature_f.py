"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.invalidMessageSignature import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidMessageSignature_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidMessageSignature

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidMessageSignature
    target = MessageTarget()
