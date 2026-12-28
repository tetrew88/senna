"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationMetadataErrors.failedUpdateApplicationExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateApplicationExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateApplicationExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateApplicationExtraData
    target = ApplicationTarget()
