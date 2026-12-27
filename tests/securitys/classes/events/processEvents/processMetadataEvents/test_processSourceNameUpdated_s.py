"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processMetadataEvents.processSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessSourceNameUpdated
    target = ProcessTarget()
