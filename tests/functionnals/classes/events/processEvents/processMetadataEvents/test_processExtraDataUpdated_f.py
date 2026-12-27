"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processMetadataEvents.processExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessExtraDataUpdated
    target = ProcessTarget()
