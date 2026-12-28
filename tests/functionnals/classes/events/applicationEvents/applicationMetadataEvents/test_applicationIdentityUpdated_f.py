"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationMetadataEvents.applicationIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationIdentityUpdated
    target = ApplicationTarget()
