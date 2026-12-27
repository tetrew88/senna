"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageMetadataErrors.failedUpdateMessageExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMessageExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMessageExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMessageExtraData
    target = MessageTarget()
