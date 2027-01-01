"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busMetadataErrors.failedUpdateBusSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBusSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBusSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBusSourceName
    target = BusTarget()
