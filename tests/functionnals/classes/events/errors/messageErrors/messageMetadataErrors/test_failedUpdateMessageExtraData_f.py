"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageMetadataErrors.failedUpdateMessageExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMessageExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMessageExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMessageExtraData
    target = MessageTarget()
