"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageMetadataErrors.failedUpdateMessageSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMessageSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMessageSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMessageSourceName
    target = MessageTarget()
