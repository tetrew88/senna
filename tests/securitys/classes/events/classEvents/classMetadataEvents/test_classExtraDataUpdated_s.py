"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_classExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassExtraDataUpdated
    target = MainClassTarget()
