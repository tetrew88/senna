"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemComponentSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemComponentSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemComponentSourceName
    target = SystemComponentTarget()
