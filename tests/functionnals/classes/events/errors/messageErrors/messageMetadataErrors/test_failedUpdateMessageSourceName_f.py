"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageMetadataErrors.failedUpdateMessageSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMessageSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMessageSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMessageSourceName
    target = MessageTarget()
