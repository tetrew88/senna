"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processMetadataEvents.processExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessExtraDataUpdated
    target = ProcessTarget()
