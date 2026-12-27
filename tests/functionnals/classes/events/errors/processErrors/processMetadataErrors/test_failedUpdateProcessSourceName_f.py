"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processMetadataErrors.failedUpdateProcessSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessSourceName
    target = ProcessTarget()
