"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemTagsEvents.operatingSystemTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_operatingSystemTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the OperatingSystemTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = OperatingSystemTagsUpdated
    target = OperatingSystemTarget()
