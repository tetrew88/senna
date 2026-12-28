"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationMetadataEvents.applicationExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationExtraDataUpdated
    target = ApplicationTarget()
