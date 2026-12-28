"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationMetadataErrors.failedUpdateApplicationExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateApplicationExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateApplicationExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateApplicationExtraData
    target = ApplicationTarget()
