"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationMetadataEvents.applicationIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationIdentityUpdated
    target = ApplicationTarget()
