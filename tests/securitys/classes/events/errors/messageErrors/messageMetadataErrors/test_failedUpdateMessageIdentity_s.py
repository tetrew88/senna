"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageMetadataErrors.failedUpdateMessageIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMessageIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMessageIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMessageIdentity
    target = MessageTarget()
