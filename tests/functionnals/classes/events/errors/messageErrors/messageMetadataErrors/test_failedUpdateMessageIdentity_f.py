"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageMetadataErrors.failedUpdateMessageIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMessageIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMessageIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMessageIdentity
    target = MessageTarget()
