"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationMetadataEvents.applicationExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationExtraDataUpdated
    target = ApplicationTarget()
