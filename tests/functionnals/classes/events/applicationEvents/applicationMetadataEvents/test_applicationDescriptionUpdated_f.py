"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationMetadataEvents.applicationDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationDescriptionUpdated
    target = ApplicationTarget()
