"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationMetadataEvents.applicationDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationDescriptionUpdated
    target = ApplicationTarget()
